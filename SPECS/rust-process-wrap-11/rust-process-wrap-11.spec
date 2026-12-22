# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name process-wrap
%global full_version 11.0.0
%global pkgname process-wrap-11

Name:           rust-process-wrap-11
Version:        11.0.0
Release:        %autorelease
Summary:        Rust crate "process-wrap"
License:        Apache-2.0 OR MIT
URL:            https://github.com/watchexec/process-wrap
#!RemoteAsset:  sha256:e3655b18489c90df24f2c401ac65f908b17210e59cf676127f79890f67f3e30e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/kill-on-drop) = %{version}
Provides:       crate(%{pkgname}/process-group) = %{version}
Provides:       crate(%{pkgname}/process-session) = %{version}
Provides:       crate(%{pkgname}/propagate-thread-death) = %{version}
Provides:       crate(%{pkgname}/reset-sigmask) = %{version}

%description
Source code for takopackized Rust crate "process-wrap"

%package     -n %{name}+creation-flags
Summary:        Wrap a Command, to spawn processes in a group or session or job etc - feature "creation-flags"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(windows-0.62/default) >= 0.62.2
Requires:       crate(windows-0.62/win32-system-threading) >= 0.62.2
Provides:       crate(%{pkgname}/creation-flags) = %{version}

%description -n %{name}+creation-flags
This metapackage enables feature "creation-flags" for the Rust process-wrap crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Wrap a Command, to spawn processes in a group or session or job etc - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/creation-flags) = %{version}
Requires:       crate(%{pkgname}/job-object) = %{version}
Requires:       crate(%{pkgname}/kill-on-drop) = %{version}
Requires:       crate(%{pkgname}/process-group) = %{version}
Requires:       crate(%{pkgname}/process-session) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust process-wrap crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+job-object
Summary:        Wrap a Command, to spawn processes in a group or session or job etc - feature "job-object"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(windows-0.62/default) >= 0.62.2
Requires:       crate(windows-0.62/win32-security) >= 0.62.2
Requires:       crate(windows-0.62/win32-system-diagnostics-toolhelp) >= 0.62.2
Requires:       crate(windows-0.62/win32-system-io) >= 0.62.2
Requires:       crate(windows-0.62/win32-system-jobobjects) >= 0.62.2
Requires:       crate(windows-0.62/win32-system-threading) >= 0.62.2
Provides:       crate(%{pkgname}/job-object) = %{version}

%description -n %{name}+job-object
This metapackage enables feature "job-object" for the Rust process-wrap crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Wrap a Command, to spawn processes in a group or session or job etc - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(indexmap-2/default) >= 2.9.0
Requires:       crate(nix-0.32/fs) >= 0.32.0
Requires:       crate(nix-0.32/poll) >= 0.32.0
Requires:       crate(nix-0.32/process) >= 0.32.0
Requires:       crate(nix-0.32/signal) >= 0.32.0
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust process-wrap crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio1
Summary:        Wrap a Command, to spawn processes in a group or session or job etc - feature "tokio1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-0.3/default) >= 0.3.30
Requires:       crate(indexmap-2/default) >= 2.9.0
Requires:       crate(nix-0.32/fs) >= 0.32.0
Requires:       crate(nix-0.32/poll) >= 0.32.0
Requires:       crate(nix-0.32/process) >= 0.32.0
Requires:       crate(nix-0.32/signal) >= 0.32.0
Requires:       crate(tokio-1/default) >= 1.38.2
Requires:       crate(tokio-1/io-util) >= 1.38.2
Requires:       crate(tokio-1/macros) >= 1.38.2
Requires:       crate(tokio-1/process) >= 1.38.2
Requires:       crate(tokio-1/rt) >= 1.38.2
Provides:       crate(%{pkgname}/tokio1) = %{version}

%description -n %{name}+tokio1
This metapackage enables feature "tokio1" for the Rust process-wrap crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        Wrap a Command, to spawn processes in a group or session or job etc - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1/default) >= 0.1.40
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust process-wrap crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
