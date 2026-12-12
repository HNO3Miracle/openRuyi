# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/charmbracelet/ultraviolet

%global go_submodules %{expand:
github.com/charmbracelet/ultraviolet 0+git20261128.6b8d4ba
}

Name:           go-github-charmbracelet-ultraviolet
Version:        0+git20261128.6b8d4ba
Release:        %autorelease
Summary:        Primitives for building terminal user interfaces in Go
License:        MIT
URL:            https://github.com/charmbracelet/ultraviolet
# Module: github.com/charmbracelet/ultraviolet@v0.0.0-20261008173134-6b8d4baf91b4
#!RemoteAsset:  sha256:87eb57acb5fec6e392f7b3d0a1b2766161637d426c72288b2912752bdaa55796
Source0:        https://proxy.golang.org/github.com/charmbracelet/ultraviolet/@v/v0.0.0-20261008173134-6b8d4baf91b4.zip#/module-0-v0.0.0-20261008173134-6b8d4baf91b4.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/x/ansi)
BuildRequires:  go(github.com/charmbracelet/x/ansi/kitty)
BuildRequires:  go(github.com/charmbracelet/x/ansi/parser)
BuildRequires:  go(github.com/charmbracelet/x/term)
BuildRequires:  go(github.com/charmbracelet/x/termios)
BuildRequires:  go(github.com/charmbracelet/x/windows)
BuildRequires:  go(github.com/clipperhouse/uax29/v2/graphemes)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/muesli/cancelreader)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/xo/terminfo)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys/unix)

Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/x/ansi)
Requires:       go(github.com/charmbracelet/x/ansi/kitty)
Requires:       go(github.com/charmbracelet/x/ansi/parser)
Requires:       go(github.com/charmbracelet/x/term)
Requires:       go(github.com/charmbracelet/x/termios)
Requires:       go(github.com/charmbracelet/x/windows)
Requires:       go(github.com/clipperhouse/uax29/v2/graphemes)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/muesli/cancelreader)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/xo/terminfo)
Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/sys/unix)

%description
Ultraviolet provides cell-based rendering, terminal input handling, a diffing
renderer, and constraint-based layout primitives for building terminal user
interfaces in Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/charmbracelet/ultraviolet"
cp -a "module-0/github.com/charmbracelet/ultraviolet@v0.0.0-20261008173134-6b8d4baf91b4/." "gopath/src/github.com/charmbracelet/ultraviolet/"
install -D -p -m 0644 "module-0/github.com/charmbracelet/ultraviolet@v0.0.0-20261008173134-6b8d4baf91b4/LICENSE" "licenses/module-0/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
# Conformance oracle tests require the unshipped go.mitchellh.com/libghostty package.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/charmbracelet/ultraviolet/internal/conformance')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
