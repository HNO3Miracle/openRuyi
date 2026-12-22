# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name socks5-protocol
%global full_version 0.3.5
%global pkgname socks5-protocol-0.3

Name:           rust-socks5-protocol-0.3
Version:        0.3.5
Release:        %autorelease
Summary:        Rust crate "socks5-protocol"
License:        MIT OR Apache-2.0
URL:            FIXME
#!RemoteAsset:  sha256:24b4925e3858bd0a1ac69668653234b4bebb0d4cd32a111c31057837d3d99117
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(thiserror-1/default) >= 1.0.0
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/io-util) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/sync) = %{version}

%description
Source code for takopackized Rust crate "socks5-protocol"

%package     -n %{name}+doc
Summary:        Provides types that can be read from `AsyncRead` and write to `AsyncWrite` - feature "doc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/io-util) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/rt-multi-thread) >= 1.0.0
Provides:       crate(%{pkgname}/doc) = %{version}

%description -n %{name}+doc
This metapackage enables feature "doc" for the Rust socks5-protocol crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
