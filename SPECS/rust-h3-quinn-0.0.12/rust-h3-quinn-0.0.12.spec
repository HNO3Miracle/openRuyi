# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name h3-quinn
%global full_version 0.0.12
%global pkgname h3-quinn-0.0.12

Name:           rust-h3-quinn-0.0.12
Version:        0.0.12
Release:        %autorelease
Summary:        Rust crate "h3-quinn"
License:        MIT
URL:            https://github.com/hyperium/h3
#!RemoteAsset:  sha256:41dac2c8d40fbb0c18ba9b0293aad69b61d0de96fbdd0b6b286bd83d9392d0cf
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(futures-util-0.3) >= 0.3.28
Requires:       crate(h3-0.0.9/default) >= 0.0.9
Requires:       crate(quinn-0.11/futures-io) >= 0.11.7
Requires:       crate(tokio-util-0.7/default) >= 0.7.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "h3-quinn"

%package     -n %{name}+datagram
Summary:        QUIC transport implementation based on Quinn - feature "datagram"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(h3-datagram-0.0.3/default) >= 0.0.3
Provides:       crate(%{pkgname}/datagram) = %{version}

%description -n %{name}+datagram
This metapackage enables feature "datagram" for the Rust h3-quinn crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        QUIC transport implementation based on Quinn - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1/default) >= 0.1.40
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust h3-quinn crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
